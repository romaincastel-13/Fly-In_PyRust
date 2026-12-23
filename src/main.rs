mod display;
mod map;
mod map_solver;
mod state;

use crate::display::*;
use crate::map::{Hub, HubsData, Map};
use crate::state::*;
use crate::map_solver::MapSolver;
use _core::hello_from_bin;

fn main() {
    let map = Map {
        nb_drones: 15,
        start_hub: 0,
        end_hub: 1,
        hubs_data: HubsData {
            coords: vec![(0, 0), (8, 5), (3, 4), (4, 3), (7, 4), (6, 6)],
            restrictions: vec![false, false, true, false, false, true],
            max_drones: vec![0, 0, 1, 2, 1, 1],
            connections_to: vec![
                vec![(2, 1), (3, 2), (1, 1)],
                vec![(4, 1), (5, 1), (0, 1)],
                vec![(0, 1), (5, 1)],
                vec![(0, 2), (4, 2)],
                vec![(3, 2), (1, 1)],
                vec![(2, 1), (1, 1)],
            ],
        },
        hubs: vec![
            Hub {
                name: "hub".to_string(),
                id: 0,
                color: "green".to_string(),
            },
            Hub {
                name: "goal".to_string(),
                id: 1,
                color: "brown".to_string(),
            },
            Hub {
                name: "roof1".to_string(),
                id: 2,
                color: "lime".to_string(),
            },
            Hub {
                name: "corridorA".to_string(),
                id: 3,
                color: "green".to_string(),
            },
            Hub {
                name: "tunnelB".to_string(),
                id: 4,
                color: "blue".to_string(),
            },
            Hub {
                name: "roof5".to_string(),
                id: 5,
                color: "gold".to_string(),
            },
        ],
    };
    let solution = MapSolver::solve(&map);
    get_default_display().display_solution(&solution, &map);
            
}
