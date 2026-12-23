# init python + rust project
uv init --build-backend maturin my-pkg
cd my-pkg


uv add --dev maturin

uv run maturin develop --uv
//
uv run maturin develop --release
//
uv run maturin build --release


# html generation
trunk ?