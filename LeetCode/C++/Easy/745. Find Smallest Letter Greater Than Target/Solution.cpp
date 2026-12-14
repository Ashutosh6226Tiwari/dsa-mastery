class Solution {
public:
    char nextGreatestLetter(vector<char>& letters, char target) {
        int left = 0, right = letters.size() - 1;
        

        if (target >= letters[right] || target < letters[0]) {
            return letters[0];
        }
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (letters[mid] <= target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        
        return letters[left];
    }
};

// Alternative simpler approach using built-in function
class Solution2 {
public:
    char nextGreatestLetter(vector<char>& letters, char target) {
        // Find first element greater than target
        auto it = upper_bound(letters.begin(), letters.end(), target);
        
        // If no element found, return first element (wraparound)
        if (it == letters.end()) {
            return letters[0];
        }
        
        return *it;
    }
};

// Linear search approach (simpler but less efficient)
class Solution3 {
public:
    char nextGreatestLetter(vector<char>& letters, char target) {
        for (char c : letters) {
            if (c > target) {
                return c;
            }
        }
        // If no character is greater than target, return first character
        return letters[0];
    }
};