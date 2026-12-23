mod display;
mod map;
mod map_solver;
mod state;

#[cfg(feature = "extension-module")]
use pyo3::prelude::*;

pub fn hello_from_bin() -> String {
    "Hello from flyin-pyrussdsdtsdasdsds!".to_string()
}

#[cfg(feature = "extension-module")]
#[pymodule]
mod _core {
    use crate::map_solver::MapSolver;
    use crate::{
        display::*,
        map::{Hub, HubsData, Map},
        state::*,
    };
    use pyo3::{prelude::*, types::PyDict};
    use std::collections::HashMap;

    #[pymodule_export]
    use PyState;

    #[pyfunction]
    fn hello_from_bin() -> String {
        "Hello from flyin-pyrust!".to_string()
    }

    // this is done for practice purpose, states could stay inside Rust, the loop 'Rust -> Python -> Rust' could be avoided
    #[pyfunction]
    fn launch_visualizer(
        py: Python<'_>,
        py_states: Vec<Py<PyState>>,
        map: &Bound<'_, PyAny>,
    ) -> PyResult<()> {
        let states: Vec<State> = py_states
            .into_iter()
            .map(|s| s.borrow(py).inner.clone())
            .collect();

        let rust_map = parse_pymap(map);

        py.detach(move || {
            get_default_display().display_solution(&states, &rust_map);
        });

        Ok(())
    }

    #[pyfunction]
    fn solve_map_in_rust(py: Python<'_>, map: &Bound<'_, PyAny>) -> Vec<PyState> {
        let rust_map = parse_pymap(map);

        let result = py.detach(|| {
            // GIL released
            MapSolver::solve(&rust_map)
        });

        result.into_iter().map(PyState::from).collect()
    }

    fn parse_pymap(map: &Bound<'_, PyAny>) -> Map {
        let mut hub_count: usize = 0;

        let mut coords = Vec::new();
        let mut max_drones = Vec::new();
        let mut connections_to_as_strings = Vec::new();
        let mut hubs = Vec::new();
        let mut restrictions = Vec::new();
        let mut map_hubnames_to_id = HashMap::new();

        let nb_drones: usize = map.getattr("nb_drones").unwrap().extract().unwrap();
        let start_hub_name: String = map
            .getattr("start_hub")
            .unwrap()
            .cast_into::<PyAny>()
            .unwrap()
            .getattr("name")
            .unwrap()
            .extract()
            .unwrap();
        let end_hub_name: String = map
            .getattr("end_hub")
            .unwrap()
            .cast_into::<PyAny>()
            .unwrap()
            .getattr("name")
            .unwrap()
            .extract()
            .unwrap();

        let py_hubs = map.getattr("hubs").unwrap().cast_into::<PyDict>().unwrap();
        for (_name, hub) in py_hubs.iter() {
            let name: String = hub.getattr("name").unwrap().extract().unwrap();
            let coord: (i32, i32) = hub.getattr("coord").unwrap().extract().unwrap();
            let max: i32 = hub.getattr("max_drones").unwrap().extract().unwrap();
            let max: u16 = if max == -1 { 0 } else { max as u16 };
            let hub_type: String = hub.getattr("type").unwrap().extract().unwrap();
            let color: String = hub.getattr("color").unwrap().extract().unwrap();
            let connections_to: Vec<(String, u16)> =
                hub.getattr("connections_to").unwrap().extract().unwrap();
            if &hub_type[..] == "blocked" {
                continue;
            };
            map_hubnames_to_id.insert(String::from(&name), hub_count);
            coords.push(coord);
            max_drones.push(max);
            connections_to_as_strings.push(connections_to);
            restrictions.push(&hub_type[..] == "restricted");
            let rust_hub = Hub {
                name,
                id: hub_count,
                color,
            };
            hubs.push(rust_hub);
            hub_count += 1;
        }

        let connections_to: Vec<Vec<(usize, u16)>> = connections_to_as_strings
            .into_iter()
            .map(|x| {
                x.into_iter()
                    .map(|(x, y)| (map_hubnames_to_id.get(&x).copied().unwrap(), y))
                    .collect()
            })
            .collect();
        let hubs_data = HubsData {
            coords,
            max_drones,
            restrictions,
            connections_to,
        };
        let start_hub = map_hubnames_to_id.get(&start_hub_name).copied().unwrap();
        let end_hub = map_hubnames_to_id.get(&end_hub_name).copied().unwrap();
        Map {
            nb_drones,
            start_hub,
            end_hub,
            hubs_data,
            hubs,
        }
    }
}
