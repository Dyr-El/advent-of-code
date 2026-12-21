fn position(c: char) -> i64 {
    match c {
        'r' => 0,
        'o' => 1,
        'y' => 2,
        'g' => 3,
        'b' => 4,
        'v' => 5,
        _ => panic!("Invalid character"),
    }
}

fn reverse_position(c: char) -> i64 {
    match c {
        'r' => 0,
        'v' => 1,
        'b' => 2,
        'g' => 3,
        'y' => 4,
        'o' => 5,
        _ => panic!("Invalid character"),
    }
}

fn steps(next: char, current: char) -> i64 {
    let next_pos = position(next);
    let current_pos = position(current);
    let diff = next_pos - current_pos;
    if diff <= 0 {
        6 + diff
    } else {
        diff
    }
}

fn calcute_steps(input: impl Iterator<Item = char>) -> i64 {
    let mut result = 0;
    let mut current_char = 'r';
    for next_char in input {
        result += steps(next_char, current_char);
        current_char = next_char;
    }
    result
}

pub fn part1(raw: &str) -> Option<i64> {
    let input_chars = raw.trim().chars();
    Some(calcute_steps(input_chars))
}

pub fn part2(raw: &str) -> Option<i64> {
    let mut input_chars: Vec<char> = raw.trim().chars().collect();
    input_chars.sort_by_key(|c| reverse_position(*c));
    Some(calcute_steps(input_chars.into_iter()))
}

#[cfg(test)]
mod tests {
    use super::{part1, part2};

    const EX_1: &str = include_str!("../../../fixtures/2026/day02/ex1.txt");
    const EX_2: &str = include_str!("../../../fixtures/2026/day02/ex2.txt");
    const EX_3: &str = include_str!("../../../fixtures/2026/day02/ex3.txt");
    const EX_4: &str = include_str!("../../../fixtures/2026/day02/ex4.txt");
    const EX_5: &str = include_str!("../../../fixtures/2026/day02/ex5.txt");
    const EX_6: &str = include_str!("../../../fixtures/2026/day02/ex6.txt");
    const EX_7: &str = include_str!("../../../fixtures/2026/day02/ex7.txt");
    const EX_8: &str = include_str!("../../../fixtures/2026/day02/ex8.txt");

    #[test]
    fn example_part1_1() {
        assert_eq!(part1(EX_1), Some(16));
    }

    #[test]
    fn example_part1_2() {
        assert_eq!(part1(EX_2), Some(11));
    }

    #[test]
    fn example_part1_3() {
        assert_eq!(part1(EX_3), Some(30));
    }

    #[test]
    fn example_part1_4() {
        assert_eq!(part1(EX_4), Some(35));
    }

    #[test]
    fn example_part2_5() {
        assert_eq!(part2(EX_5), Some(32));
    }

    #[test]
    fn example_part2_6() {
        assert_eq!(part2(EX_6), Some(33));
    }

    #[test]
    fn example_part2_7() {
        assert_eq!(part2(EX_7), Some(55));
    }

    #[test]
    fn example_part2_8() {
        assert_eq!(part2(EX_8), Some(103));
    }
}
