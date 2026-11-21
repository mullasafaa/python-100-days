
import re


# ==========================================
# 1. Clean Name - String Methods
# ==========================================

def clean_name(name):
    name = name.lower()
    name = name.strip()
    name = name.title()
    return name


print(clean_name("   sAfAa mUlLa   "))


# ==========================================
# 2. Process Skills - split() and join()
# ==========================================

def process_skills(text):
    text = text.strip()
    list_text = text.split(",")

    for i in range(len(list_text)):
        list_text[i] = list_text[i].strip()

    skill_set = " | ".join(list_text)
    return skill_set


print(process_skills("  Java, Python, SQL, AI  "))


# ==========================================
# 3. Valid Anagram - LeetCode 242
# Dictionary approach: O(n) time
# ==========================================

def valid_anagram(s, t):
    if len(s) != len(t):
        return False

    s_dict = {}
    t_dict = {}

    for char in s:
        if char in s_dict:
            s_dict[char] += 1
        else:
            s_dict[char] = 1

    for char in t:
        if char in t_dict:
            t_dict[char] += 1
        else:
            t_dict[char] = 1

    return s_dict == t_dict


print(valid_anagram("anagram", "nagaram"))  # True
print(valid_anagram("rat", "car"))          # False
print(valid_anagram("listen", "silent"))    # True


# ==========================================
# 4. Longest Common Prefix - LeetCode 14
# ==========================================

def long_cmn_prefix(strs):
    if not strs:
        return ""

    prefix = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix


print(long_cmn_prefix(["flower", "flow", "flight"]))
# fl

print(long_cmn_prefix(["dog", "racecar", "car"]))
# ""


# ==========================================
# 5. Reverse Words in a String - LeetCode 151
# ==========================================

def rev_str(text):
    text = text.strip()
    list_str = text.split()
    list_str.reverse()

    rev_text = " ".join(list_str)
    return rev_text


print(rev_str("  the sky is blue  "))
# blue is sky the


# ==========================================
# 6. Is Subsequence - LeetCode 392
# Two pointers approach
# ==========================================

def subseq(s, t):
    i = 0
    j = 0

    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
            j += 1
        else:
            j += 1

    return i == len(s)


print(subseq("abc", "ahbgdc"))  # True
print(subseq("abc", "acb"))     # False
print(subseq("axc", "ahbgdc"))  # False
print(subseq("", "ahbgdc"))     # True


# ==========================================
# 7. Count Words
# ==========================================

def count_words(text):
    words = text.split()
    return len(words)


print(count_words("  Python is fun to learn  "))
# 5


# ==========================================
# 8. Text Cleaner - Regex
# Extract emails and phone numbers
# ==========================================

def text_cleaner(text):
    text = text.strip()

    email_pattern = r"[\w.-]+@[\w.-]+\.\w+"
    phone_pattern = r"\d+"

    email_list = re.findall(email_pattern, text)
    phone_list = re.findall(phone_pattern, text)

    result = {
        "emails": email_list,
        "phones": phone_list
    }

    return result


text = "Contact Safaa at safaa@gmail.com or call 0501234567"

print(text_cleaner(text))
# {
#   'emails': ['safaa@gmail.com'],
#   'phones': ['0501234567']
# }
