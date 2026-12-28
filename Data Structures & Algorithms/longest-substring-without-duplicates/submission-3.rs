use std::collections::HashMap;

impl Solution {
    pub fn length_of_longest_substring(s: String) -> i32 {
        let chars: Vec<char> = s.chars().collect();
        let mut last_seen: HashMap<char, usize> = HashMap::new();
        let mut left = 0;
        let mut longest = 0;

        for (right, &ch) in chars.iter().enumerate() {
            if let Some(&previous) = last_seen.get(&ch) {
                left = left.max(previous + 1);
            }

            last_seen.insert(ch, right);
            longest = longest.max(right - left + 1);
        }

        longest as i32
    }
}