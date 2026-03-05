from collections import Counter
import re
import math
import json

def analyze_text(text):
    vowels = 'aeiouAEIOU'
    
    cleaned = re.sub(r'\s+', '', text)
    total = len(cleaned)
    
    if total == 0:
        return {"error": "Empty text provided"}
    
    # Character frequency
    frequency = Counter(cleaned)
    freq_table = []
    
    for symbol, count in frequency.items():
        percent = round((count/total)*100, 2)
        is_vowel = symbol in vowels
        freq_table.append({
            "symbol": symbol,
            "count": count,
            "percent": percent,
            "type": "Vowel" if is_vowel else "Consonant"
        })
    
    freq_table.sort(key=lambda x: x["count"], reverse=True)
    
    # Calculate statistics
    vowel_count = sum(1 for c in cleaned if c in vowels)
    consonant_count = total - vowel_count
    unique_symbols = len(frequency)
    
    # Vowel and consonant breakdown
    vowel_freq = Counter(c for c in cleaned if c in vowels)
    consonant_freq = Counter(c for c in cleaned if c not in vowels)
    
    top_vowels = [(v, vowel_freq[v]) for v in sorted(vowel_freq, key=lambda x: vowel_freq[x], reverse=True)[:5]]
    top_consonants = [(c, consonant_freq[c]) for c in sorted(consonant_freq, key=lambda x: consonant_freq[x], reverse=True)[:5]]
    
    # N-grams or patterns
    bigrams = []
    trigrams = []
    
    for i in range(len(cleaned)-1):
        bigrams.append(cleaned[i:i+2])
    for i in range(len(cleaned)-2):
        trigrams.append(cleaned[i:i+3])
    
    top_bigrams = Counter(bigrams).most_common(5)
    top_trigrams = Counter(trigrams).most_common(5)
    
    # Find repeated sequences
    repeated_chars = {}
    for i in range(len(cleaned)):
        char = cleaned[i]
        if i + 1 < len(cleaned) and cleaned[i+1] == char:
            repeated_chars[char] = repeated_chars.get(char, 0) + 1
    
    repeated_sequences = sorted(repeated_chars.items(), key=lambda x: x[1], reverse=True)[:5]
    
    # Entropy calculation
    entropy = 0
    for count in frequency.values():
        p = count / total
        entropy -= p * math.log2(p) if p > 0 else 0
    entropy = round(entropy, 2)
    
    # Complexity score (0-100)
    complexity = min(100, int((unique_symbols / total) * 1000 * (1 + entropy / 5)))
    
    # Case analysis
    uppercase = sum(1 for c in text if c.isupper())
    lowercase = sum(1 for c in text if c.islower())
    
    # Analysis insights
    insights = []
    
    if vowel_count > consonant_count:
        insights.append(f"🔤 High vowel ratio ({round(vowel_count/total*100, 1)}%) - Language might be vowel-rich or have many suffixes")
    else:
        insights.append(f"🔤 Low vowel ratio ({round(vowel_count/total*100, 1)}%) - Suggests consonant clusters (like Germanic languages)")
    
    if unique_symbols <= 10:
        insights.append(f"⚙️ Only {unique_symbols} unique symbols - Suggests an efficient or limited writing system")
    elif unique_symbols > 50:
        insights.append(f"🎨 {unique_symbols} unique symbols - Complex writing system, possibly ideographic or with diacritics")
    
    if entropy > 4.5:
        insights.append("📊 Very high entropy - Characters are well-distributed with balanced frequency")
    elif entropy > 3:
        insights.append("📊 Good entropy - Moderate character distribution")
    elif entropy < 2:
        insights.append("📊 Low entropy - Few characters dominate the text heavily")
    
    if complexity > 70:
        insights.append(f"🔥 High complexity ({complexity}/100) - Sophisticated text with diverse character usage")
    elif complexity < 30:
        insights.append(f"🎯 Simple structure ({complexity}/100) - Limited character variety")
    
    if repeated_sequences:
        insights.append(f"🔁 Found repeated sequences - Suggests patterns or affixes in the language")
    
    return {
        "frequency": freq_table,
        "bigrams": top_bigrams,
        "trigrams": top_trigrams,
        "insights": insights,
        "top_vowels": top_vowels,
        "top_consonants": top_consonants,
        "repeated_sequences": repeated_sequences,
        "stats": {
            "total_chars": total,
            "unique_symbols": unique_symbols,
            "vowels": vowel_count,
            "consonants": consonant_count,
            "entropy": entropy,
            "complexity": complexity,
            "vowel_percent": round(vowel_count/total*100, 1),
            "consonant_percent": round(consonant_count/total*100, 1),
            "uppercase": uppercase,
            "lowercase": lowercase
        }
    }