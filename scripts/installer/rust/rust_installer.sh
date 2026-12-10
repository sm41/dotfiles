# !/bin/bash
set -eu

export  CARGO_HOME="${XDG_DATA_HOME}/cargo"
export RUSTUP_HOME="${XDG_DATA_HOME}/rustup"

curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh