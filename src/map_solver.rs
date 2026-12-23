use crate::display::{Display, *};
use crate::map::Map;
use crate::state::*;

pub struct MapSolver {}

impl MapSolver {
    pub fn solve(map: &Map) -> Vec<State> {
        let mut res = Vec::new();
        println!("{}", map.hubs.get(map.start_hub).unwrap().name);
        println!("{:#?}", map);
        res.push(State::new());
        res
    }
}
