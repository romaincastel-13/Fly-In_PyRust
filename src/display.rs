use crate::{map::Map, state::{self, *}};
use macroquad::prelude::*;

pub trait Display {
    fn display_solution(&self, states: Vec<State>, map: Map);
}
#[allow(dead_code)]
pub fn get_default_display() -> impl Display {
    WindowedDisplay::new()
}
#[allow(dead_code)]
pub fn get_simple_display() -> impl Display {
    SimpleConsoleDisplay {}
}

struct SimpleConsoleDisplay {}

impl Display for SimpleConsoleDisplay {
    fn display_solution(&self, states: Vec<State>, _map: Map) {
        println!("state: {:#?}", states);
    }
}

struct WindowedDisplay {
}

impl WindowedDisplay {
    fn new() -> Self {
        Self {}
    }

    // fn update(&mut self) {
    //     if is_key_pressed(KeyCode::Escape) {
    //         std::process::exit(0);
    //     }
    // }

    // fn draw(&self) {
    //     clear_background(WHITE);

    //     set_camera(&self.camera);

    //     draw_circle(100.0, 100.0, 30.0, RED);

    //     set_default_camera();

    //     draw_text("Hello!", 20.0, 30.0, 30.0, RED);
    // }
}

impl Display for WindowedDisplay {
    fn display_solution(&self, states: Vec<State>, map: Map) {

        macroquad::Window::from_config(macroquad::conf::Conf::default(), async move {
            loop {
                clear_background(Color::new(0.05, 0.05, 0.08, 1.0));

                draw_text(format!("Hello from Macroquad! {:?}", states[0]), 20.0, 40.0, 30.0, WHITE);

                draw_rectangle(100.0, 100.0, 200.0, 100.0, RED);
                draw_circle_lines(200.0, 200.0, 100.0, 50.0, GREEN);


                if is_key_pressed(KeyCode::Escape) {
                    break;
                }

                next_frame().await;
            }
        });
    }
}


    // // miniquad
    // struct Visualizer;

    // impl EventHandler for Visualizer {
    //     fn update(&mut self) {}

    //     fn draw(&mut self) {
    //         let mut ctx = miniquad::window::new_rendering_backend();

    //         ctx.begin_default_pass(PassAction::clear_color(0.05, 0.05, 0.08, 1.0));

    //         ctx.end_render_pass();
    //         ctx.commit_frame();
    //     }
    // }