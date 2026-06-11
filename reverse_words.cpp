#include <string>
#include <cassert>
#include <cctype>
#include <utility>

std::string reverse_words(const std::string &str)
{
    std::string result = str;
    const int length = result.length();
    int i = 0;
    int j = 0;
    while (i < length)
    {
        // Skip non alphanumeric characters
        if (!std::isalnum(static_cast<unsigned char>(result[i])))
        {
            i++;
            continue;
        }

        //Find the end of the word
        j = i;
        while (j < length && std::isalnum(static_cast<unsigned char>(result[j])))
        {
            j++;
        }

        //Reverse the word
        int start = i;
        int end = j - 1;
        while (start <= end)
        {
            std::swap(result[start], result[end]);
            start++;
            end--;
        }

        i = j;
    }
    
    return result;
}

int main()
{
    std::string test_str = "String; 2be reversed...";
    assert(reverse_words(test_str) == "gnirtS; eb2 desrever...");

    // empty string
    assert(reverse_words("") == "");
    // single word
    assert(reverse_words("hello") == "olleh");
    //no alphanumerics
    assert(reverse_words("...,;") == "...,;");
    //single character
    assert(reverse_words("a") == "a");
    //digits
    assert(reverse_words("12345") == "54321");
    //multiple spaces
    assert(reverse_words("  spaced  out  ") == "  decaps  tuo  ");
    //ending in trailing spaces
    assert(reverse_words("ab cd") == "ba dc");
    return 0;
}