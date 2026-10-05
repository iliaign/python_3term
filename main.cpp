#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

using std::string;
using std::vector;

class Solution {
public:
    bool not_ideal_canConstruct(string ransomNote, string magazine) {
        std::unordered_map<char, int> magazine_chastots;
        for( size_t i = 0 ; i< magazine.size(); ++i){
            if (magazine_chastots.find(magazine[i])  != magazine_chastots.end()){
                ++ magazine_chastots[magazine[i]];
            }
            else{
                magazine_chastots[magazine[i]] = 1;
            }
        }


        for(size_t i = 0 ; i< ransomNote.size(); ++i ){
            if (magazine_chastots.find(ransomNote[i]) == magazine_chastots.end()){
                return false;
            }
            else{
                -- magazine_chastots[ransomNote[i]];
                if (magazine_chastots[ransomNote[i]] < 0){
                    return false;
                }
            }
        }
        return true;
    }

    bool canConstruct(string ransomNote, string magazine){
        std::vector<int> cnt(26);
        for(char c: magazine){
            cnt[c - 'a']++;
        }
        for (char c: ransomNote){
            if (--cnt[c-'a']<0){
                return false;
            }
        }
        return true;
    }
    
    int removeDuplicates(vector<int>& nums) {
        //номмер уникальноо символа
        int k = 0;
        for (size_t i = 1; i<nums.size(); ++i){
            if (nums[i-1]!= nums[i]){
                nums[k] = nums[i-1];
            }
            else{
                ++k;
            }

        }
        return k;
    }


};