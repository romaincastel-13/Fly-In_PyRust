#[cfg(feature = "extension-module")]
use pyo3::prelude::*;


#[derive(Debug, Clone)]
pub struct State{
    pub drone_locations: Vec<u16>,
    pub are_drones_restricted: Vec<bool>
}

impl State {
    pub fn new() -> Self {
        State {
           drone_locations: Vec::new(),
           are_drones_restricted: Vec::new() 
        }
    }

}

#[cfg(feature = "extension-module")]
#[pyclass(name = "State")]
pub struct PyState {
    pub inner: State,
}

#[cfg(feature = "extension-module")]
#[pymethods]
impl PyState {
    #[getter]
    fn drone_locations(&self) -> Vec<u16> {
        self.inner.drone_locations.clone()
    }

    #[getter]
    fn are_drones_restricted(&self) -> Vec<bool> {
        self.inner.are_drones_restricted.clone()
    }
    
}

#[cfg(feature = "extension-module")]
impl From<State> for PyState {
    fn from(state: State) -> Self {
        Self { inner: state }
    }
}
