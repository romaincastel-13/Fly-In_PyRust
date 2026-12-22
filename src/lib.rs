mod map;
mod map_solver;
mod display;

#[cfg(feature = "extension-module")]
use pyo3::prelude::*;

pub fn hello_from_bin() -> String {
    "Hello from flyin-pyrussdsdtsdasdsds!".to_string()
}

#[cfg(feature = "extension-module")]
#[pymodule]
mod _core {
    use crate::{display::*, map::{Hub, HubsData, Map}};
    use pyo3::{prelude::*, types::PyDict};
    use std::collections::HashMap;
    use crate::map_solver::MapSolver;

    #[pyfunction]
    fn hello_from_bin() -> String {
        "Hello from flyin-pyrust!".to_string()
    }

    #[pyfunction]
    fn solve_map_in_rust(map: &Bound<'_, PyAny>) -> PyResult<()> {
        let mut hub_count: usize = 0;

        let mut coords = Vec::new();
        let mut max_drones = Vec::new();
        let mut connections_to_as_strings = Vec::new();
        let mut hubs = Vec::new();
        let mut restrictions = Vec::new();
        let mut map_hubnames_to_id = HashMap::new();

        let nb_drones: usize = map.getattr("nb_drones")?.extract()?;
        let start_hub_name: String = map.getattr("start_hub")?.cast_into::<PyAny>()?.getattr("name")?.extract()?;
        let end_hub_name: String = map.getattr("end_hub")?.cast_into::<PyAny>()?.getattr("name")?.extract()?;

        let py_hubs = map.getattr("hubs")?.cast_into::<PyDict>()?;
        for (name, hub) in py_hubs.iter() {
            let name: String = hub.getattr("name")?.extract()?;
            let coord: (i32, i32) = hub.getattr("coord")?.extract()?;
            let max: i32 = hub.getattr("max_drones")?.extract()?;
            let max:u16 = if max == -1 {0} else {max as u16};
            let hub_type: String = hub.getattr("type")?.extract()?;
            let color: String = hub.getattr("color")?.extract()?;
            let connections_to: Vec<(String, u16)> = hub.getattr("connections_to")?.extract()?;
            if &hub_type[..] == "blocked" {continue;};
            map_hubnames_to_id.insert(String::from(&name), hub_count);
            coords.push(coord);
            max_drones.push(max);
            connections_to_as_strings.push(connections_to);
            restrictions.push(&hub_type[..]=="restricted");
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
        let hubs_data = HubsData{coords, max_drones, restrictions, connections_to}; 
        let start_hub = map_hubnames_to_id.get(&start_hub_name).copied().unwrap();
        let end_hub = map_hubnames_to_id.get(&end_hub_name).copied().unwrap();
        let map = Map {
            nb_drones,
            start_hub,
            end_hub,
            hubs_data,
            hubs,
        };
        MapSolver::solve(map, Some(Box::new(get_simple_display())));
        Ok(())
    }
}
