// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
// No console window on Windows in a release build.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    truefill_app::run()
}
