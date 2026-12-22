
#[derive(Debug)]
pub struct Hub{
    pub name: String,
    pub id: usize,
    pub color: String,
}

#[derive(Debug)]
pub struct HubsData {
    pub coords: Vec<(i32, i32)>,
    pub restrictions: Vec<bool>,
    pub max_drones: Vec<u16>, // 0 for infinite
    pub connections_to: Vec<Vec<(usize, u16)>> // connection's id, connection max slots
}

#[derive(Debug)]
pub struct Map{
    pub nb_drones: usize,
    pub start_hub: usize,
    pub end_hub: usize,
    pub hubs_data: HubsData,
    pub hubs: Vec<Hub>,
}

#[derive(Debug)]
pub struct State{
    pub drone_locations: Vec<u16>,
    pub restrictions: Vec<bool>
}

impl State {
    pub fn new() -> Self {
        State {
           drone_locations: Vec::new(),
           restrictions: Vec::new() 
        }
    }

}

