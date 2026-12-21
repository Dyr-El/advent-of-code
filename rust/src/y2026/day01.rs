pub fn part1(raw: &str) -> i64 {
    let mut counts = raw
        .split_whitespace()
        .map(|s| s.parse::<i64>().unwrap())
        .fold(std::collections::HashMap::new(), |mut acc, value| {
            *acc.entry(value).or_insert(0) += 1;
            acc
        })
        .into_iter()
        .collect::<Vec<(i64, i64)>>();
    counts.sort_by(|&(_, count1), &(_, count2)| count2.cmp(&count1));
    counts
        .into_iter()
        .take(3)
        .map(|(value, _count)| value)
        .product()
}

pub fn part2(raw: &str) -> i64 {
    let mut counts = raw
        .split_whitespace()
        .map(|s| s.parse::<i64>().unwrap())
        .fold(std::collections::HashMap::new(), |mut acc, value| {
            *acc.entry(value).or_insert(0) += 1;
            acc
        })
        .into_iter()
        .collect::<Vec<(i64, i64)>>();
    counts.sort_by(|&(_, count1), &(_, count2)| count1.cmp(&count2));
    counts
        .into_iter()
        .take(3)
        .map(|(value, _count)| value)
        .product()
}

#[cfg(test)]
mod tests {
    use super::{part1, part2};

    const EXAMPLE: &str = include_str!("../../../fixtures/2026/day01/example.txt");

    #[test]
    fn example_part1() {
        assert_eq!(part1(EXAMPLE), 186_276);
    }

    #[test]
    fn example_part2() {
        assert_eq!(part2(EXAMPLE), 193_050);
    }
}
