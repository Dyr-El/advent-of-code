use std::env;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::ExitCode;
use std::time::Instant;

use aoc::y2026::day01;

const USAGE: &str = "Usage: aoc YEAR DAY [--part 1|2|both] [--input PATH]";

type Part = fn(&str) -> Option<i64>;

fn main() -> ExitCode {
    let args: Vec<_> = env::args().skip(1).collect();
    if args.iter().any(|arg| arg == "--help" || arg == "-h") {
        println!("{USAGE}");
        return ExitCode::SUCCESS;
    }

    match run(&args) {
        Ok(()) => ExitCode::SUCCESS,
        Err(message) => {
            eprintln!("{message}");
            ExitCode::FAILURE
        }
    }
}

fn run(args: &[String]) -> Result<(), String> {
    let mut dates = Vec::new();
    let mut parts = "both";
    let mut input = None;
    let mut args = args.iter().map(String::as_str);

    while let Some(arg) = args.next() {
        let (option, inline_value) = arg
            .split_once('=')
            .map_or((arg, None), |(option, value)| (option, Some(value)));

        match option {
            "--part" | "--input" => {
                let value = inline_value
                    .or_else(|| args.next().filter(|value| !value.starts_with("--")))
                    .ok_or_else(|| format!("{option} requires a value.\n{USAGE}"))?;
                if option == "--part" {
                    parts = value;
                } else {
                    input = Some(PathBuf::from(value));
                }
            }
            _ if !arg.starts_with('-') => dates.push(arg),
            _ => return Err(format!("Unknown option: {arg}\n{USAGE}")),
        }
    }

    let [year, day] = dates.as_slice() else {
        return Err(USAGE.to_string());
    };
    let year = year
        .parse::<u16>()
        .ok()
        .filter(|year| (2015..=9999).contains(year))
        .ok_or("Year must be between 2015 and 9999.")?;
    let day = day
        .parse::<u8>()
        .ok()
        .filter(|day| (1..=25).contains(day))
        .ok_or("Day must be between 1 and 25.")?;
    let selected: &[usize] = match parts {
        "1" => &[1],
        "2" => &[2],
        "both" => &[1, 2],
        _ => return Err("--part must be 1, 2, or both.".to_string()),
    };

    let solution: [Part; 2] = match (year, day) {
        (2026, 1) => [|raw| Some(day01::part1(raw)), |raw| Some(day01::part2(raw))],
        (2026, 2) => [aoc::y2026::day02::part1, aoc::y2026::day02::part2],
        // Scaffolded days go here.
        _ => return Err(format!("No solution module for {year} day {day}.")),
    };

    let path = input.unwrap_or_else(|| {
        Path::new(env!("CARGO_MANIFEST_DIR")).join(format!("../inputs/{year}/day{day:02}.txt"))
    });
    let raw = fs::read_to_string(&path)
        .map_err(|error| format!("Could not read input {}: {error}", path.display()))?;

    let mut unimplemented = false;
    for &part in selected {
        let start = Instant::now();
        if let Some(answer) = solution[part - 1](&raw) {
            let elapsed_ms = start.elapsed().as_secs_f64() * 1000.0;
            println!("Part {part} ({elapsed_ms:.3} ms): {answer}");
        } else {
            eprintln!("Part {part}: not implemented.");
            unimplemented = true;
        }
    }

    if unimplemented {
        Err("One or more selected parts are unimplemented.".to_string())
    } else {
        Ok(())
    }
}
