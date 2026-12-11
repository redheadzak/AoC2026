use std::collections::HashMap;
use std::fs;

fn main() {
    let input = fs::read_to_string("../data/day1")
        .expect("Failed to read file");
        
    let totals: HashMap<i32, i32> = input
        .lines()
        .filter_map(|line| line.trim().parse::<i32>().ok())
        .fold(HashMap::new(), |mut acc, num| {
            *acc.entry(num).or_insert(0) += 1;
            acc
        });

    let mut sorted: Vec<_> = totals.into_iter().collect();
    sorted.sort_by(|a, b| b.1.cmp(&a.1));

    let total: i32 = sorted.iter().take(3)
        .map(|(key, _)| *key)
        .product();
    println!("Total: {}", total);
}