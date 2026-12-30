import time  # time एक Built-in Library है, जिसका उपयोग समय मापने और समय से जुड़े काम करने के लिए होता है।
import random  # random एक Built-in Library है, जिसका उपयोग किसी सूची में से कोई चीज़ अचानक चुनने के लिए होता है।

sentences = [  # List एक ऐसी संरचना है जिसमें हम एक से अधिक चीज़ों को एक साथ Store कर सकते हैं।
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "This is the way for us to reference the object of the class."
]

def measure_accuracy(user_input, test_sentence):  # def का उपयोग Function बनाने के लिए होता है; यह Function User की Typing Accuracy मापता है।
    correct_chars = sum(1 for a, b in zip(user_input, test_sentence) if a == b)  # zip() दोनों Text के अक्षरों की तुलना करता है और sum() सही अक्षरों की कुल संख्या गिनता है।
    accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0  # len() कुल अक्षर गिनता है और सही अक्षरों के प्रतिशत से Accuracy निकालता है; Text खाली होने पर 0 देता है।
    return accuracy  # return Function से निकला हुआ Accuracy Result वापस भेजता है।

def typing_test():  # यह Function पूरा Typing Test चलाता है और उसका Result दिखाता है।
    test_sentence = random.choice(sentences)  # random.choice() List में से कोई एक Sentence अचानक चुनता है।
    print("Type the following sentence as fast as you can:")  # print() स्क्रीन पर दिया गया संदेश दिखाता है।
    print(test_sentence)  # चुना हुआ Sentence स्क्रीन पर दिखाता है।
    input("Press Enter when you are ready...")  # input() User के Enter दबाने का इंतज़ार करता है।
    start_time = time.time()  # time.time() वर्तमान समय को Seconds में Store करता है ताकि Typing का शुरुआती समय पता चल सके।
    user_input = input("\nStart typing:\n")  # input() User द्वारा Type किए गए Sentence को user_input में Store करता है।
    end_time = time.time()  # Typing पूरी होने के बाद time.time() वर्तमान समय लेकर अंतिम समय Store करता है।
    time_taken = end_time - start_time  # शुरुआती समय को अंतिम समय से घटाकर Typing में लगा कुल समय निकालता है।
    word_count = len(test_sentence.split(" "))  # split() Sentence को शब्दों में बाँटता है और len() कुल शब्दों की संख्या गिनता है।

    print("Results:")  # Typing Test के Result की Heading दिखाता है।
    print(f"Time taken: {time_taken} seconds")  # f-string की मदद से Typing में लगा समय स्क्रीन पर दिखाता है।
    print(f"Words typed: {word_count}")  # कुल शब्दों की संख्या स्क्रीन पर दिखाता है।
    print(f"Typing speed: {word_count / (time_taken / 60):.2f} words per minute")  # कुल शब्दों को मिनट में बदले गए समय से भाग देकर Typing Speed निकालता है और .2f Result को दो दशमलव तक दिखाता है।
    accuracy = measure_accuracy(user_input, test_sentence)  # measure_accuracy() Function को दोनों Sentences देकर Typing Accuracy निकालता है।
    print(f"Accuracy: {accuracy:.2f}%")  # Typing Accuracy को दो दशमलव तक प्रतिशत में दिखाता है।

typing_test()  # typing_test() Function को Call करके पूरा Typing Test शुरू करता है।