use crate::map::*;

pub trait Display {
    fn display_state(&self, state: &State, previous_state: Option<&State>);
}
#[allow(dead_code)]
pub fn get_default_display() -> impl Display {
    WindowedDisplay {}
}
#[allow(dead_code)]
pub fn get_simple_display() -> impl Display {
    SimpleConsoleDisplay {}
}

struct SimpleConsoleDisplay {}
impl Display for SimpleConsoleDisplay {
    fn display_state(&self, state: &State, _previous_state: Option<&State>) {
        println!("state: {:#?}", state);
    }
}

struct WindowedDisplay {}
impl Display for WindowedDisplay {
    fn display_state(&self, state: &State, previous_state: Option<&State>) {}
}
