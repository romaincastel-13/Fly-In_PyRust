use crate::map::Map;
use crate::state::*;

pub struct MapSolver {}

impl MapSolver {
    pub fn solve(map: &Map) -> Vec<State> {
        let mut res = Vec::new();
        println!("{}", map.hubs.get(map.start_hub).unwrap().name);
        println!("{:#?}", map);
        // for testing purpose (display) : TO BE REMOVED
        res.push(State{drone_locations: vec![0], are_drones_restricted: Vec::new()});
        res.push(State{drone_locations: vec![1], are_drones_restricted: Vec::new()});
        res.push(State{drone_locations: vec![3], are_drones_restricted: Vec::new()});
        res
    }
}
