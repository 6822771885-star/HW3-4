#6822771885
def K():
    word_counts = {}
    
    while True:
        line = input("Enter a line (or 'END' to finish): ")
        
        if line.strip().lower() == 'end':
            break
        
        line_cleaned = line.replace('.', '').replace(',', '')
        
        words = line_cleaned.split()
        for w in words:
            w_lower = w.lower()
            word_counts[w_lower] = word_counts.get(w_lower, 0) + 1
            
    count_1_2 = 0
    count_3_4 = 0
    count_more_4 = 0

    for count in word_counts.values():
        if 1 <= count <= 2:
            count_1_2 += 1
        elif 3 <= count <= 4:
            count_3_4 += 1
        elif count > 4:
            count_more_4 += 1
            
    print()
    print(f"1. Number of words that appear once or twice: {count_1_2}")
    print(f"2. Number of words that appear three and four times: {count_3_4}")
    print(f"3. Number of words that appear more than four times: {count_more_4}")

if __name__ == "__main__":
    K()
