use crate::display::{Display, *};
use crate::map::{Map, State};

pub struct MapSolver {}

impl MapSolver {
    pub fn solve(map: Map, display: Option<Box<dyn Display>>) -> ()
    {
        println!("{}", map.hubs.get(map.start_hub).unwrap().name);
        println!("{:#?}", map);
        let state = State::new();
        if let Some(actual_display) = display {
            actual_display.display_state(&state, None)
        };
    }
}
