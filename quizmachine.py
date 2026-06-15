import random
import datetime

QUESTIONS_BANK = [
    {
        "question": "Ποια γλώσσα προγραμματισμού είναι η πιο γνωστή για back‑end και web σε modern frameworks;",
        "options": ["Java", "Python", "C++", "HTML"],
        "correct": 1
    },
    {
        "question": "Τι είναι η μεταβλητή στον προγραμματισμό;",
        "options": [
            "Μια σταθερή τιμή που δεν αλλάζει ποτέ",
            "Ένας χώρος στη μνήμη που αποθηκεύει τιμή και μπορεί να αλλάζει",
            "Μια εντολή που πάντα τερματίζει το πρόγραμμα",
            "Ένα σχόλιο στον κώδικα"
        ],
        "correct": 1
    },
    {
        "question": "Ποιος τύπος δεδομένων χρησιμοποιείται για ακέραιους αριθμούς;",
        "options": ["string", "float", "int", "bool"],
        "correct": 2
    },
    {
        "question": "Ποια εντολή σε Python τυπώνει κείμενο στην οθόνη;",
        "options": ["read", "print", "write", "show"],
        "correct": 1
    },
    {
        "question": "Ποια δομή χρησιμοποιείται για επανάληψη (loop) στον περισσότερο κοινό προγραμματισμό;",
        "options": ["if", "for", "return", "def"],
        "correct": 1
    },
    {
        "question": "Τι κάνει η εντολή 'if' στον προγραμματισμό;",
        "options": [
            "Δημιουργεί μια συνάρτηση",
            "Εμφανίζει ένα μήνυμα στην οθόνη",
            "Εκτελεί κώδικα μόνο αν μια συνθήκη είναι αληθής",
            "Διαβάζει αρχεία"
        ],
        "correct": 2
    },
    {
        "question": "Ποια λέξη χρησιμοποιείται συνήθως για να δηλώσουμε μια συνάρτηση στο Python;",
        "options": ["function", "method", "def", "class"],
        "correct": 2
    },
    {
        "question": "Ποιος τύπος δεδομένων χρησιμοποιείται για κείμενο (π.χ. 'Hello');",
        "options": ["int", "float", "string", "bool"],
        "correct": 2
    },
    {
        "question": "Ποια η σωστή σύνταξη για input σε Python;",
        "options": [
            "input = input()",
            "data = input()",
            "scan(data)",
            "get.input()"
        ],
        "correct": 1
    },
    {
        "question": "Πώς αποθηκεύεται η αποτίμηση ενός Boolean σε μια μεταβλητή;",
        "options": ["True/False", "1/0", "Yes/No", "On/Off"],
        "correct": 0
    },
    {
        "question": "Ποια εντολή στο Python τερματίζει την εκτέλεση μιας συνάρτησης και επιστρέφει τιμή;",
        "options": ["end", "stop", "return", "break"],
        "correct": 2
    },
    {
        "question": "Ποια δομή χρησιμοποιείται για να επιλέγουμε διαφορετικό κώδικα με βάση τη συνθήκη;",
        "options": ["if-else", "for loop", "while loop", "print"],
        "correct": 0
    },
    {
        "question": "Τι είναι ένα 'loop' στον προγραμματισμό;",
        "options": [
            "Μια δομή που απαιτεί μια μόνο φορά την εκτέλεση κώδικα",
            "Μια δομή που επαναλαμβάνει τον κώδικα πολλές φορές",
            "Ένας τύπος δεδομένων",
            "Μια συνάρτηση χωρίς παράμετρο"
        ],
        "correct": 1
    },
    {
        "question": "Ποια γλώσσα προγραμματισμού χρησιμοποιείται συχνά για web στην πλευρά του client (browser);",
        "options": ["Python", "Java", "JavaScript", "C#"],
        "correct": 2
    },
    {
        "question": "Ποια η διαφορά μεταξύ μιας συνάρτησης και μιας μεταβλητής;",
        "options": [
            "Η συνάρτηση αποθηκεύει μόνο αριθμούς, η μεταβλητή μόνο κείμενο",
            "Η συνάρτηση εκτελεί κάποιον κώδικα και μπορεί να επιστρέφει τιμή, η μεταβλητή απλώς αποθηκεύει τιμή",
            "Δεν υπάρχει διαφορά",
            "Η συνάρτηση δεν μπορεί να χρησιμοποιηθεί ξανά"
        ],
        "correct": 1
    },
]

def get_random_questions(n=10):
    if len(QUESTIONS_BANK) < n:
        n = len(QUESTIONS_BANK)
    return random.sample(QUESTIONS_BANK, n)

def run_quiz():
    print("\nΤο quiz ξεκίνησε\n")
    questions = get_random_questions(10)  
    score = 0

    for i, q in enumerate(questions, 1):
        print(f"\n--- Ερώτηση {i} ---")
        print(q["question"])
        print("Επιλογές:")
        for idx, opt in enumerate(q["options"]):
            print(f"  {idx + 1}. {opt}")

        while True:
            try:
                choice = int(input("--> Επιλογή (1-4): ")) - 1
                if 0 <= choice <= 3:
                    break
                else:
                    print("Παρακαλώ επιλέξτε 1-4.")
            except ValueError:
                print("Παρακαλώ εισάγετε αριθμό.")

        if choice == q["correct"]:
            print("✅ Σωστό!")
            score += 1
        else:
            corr = q["options"][q["correct"]]
            print(f"❌ Λάθος Σωστή: {corr}")

    print(f"\nΤελικό σκορ: {score}/{len(questions)}")
    return score, len(questions)

def save_result(username, score, total):
    filename = "quizmachine_results.txt"
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    result_line = f"{now} | Χρήστης: {username} | Σκορ: {score}/{total}\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(result_line)

    print(f"\nΤο αποτέλεσμα σώθηκε στο {filename}")

def main():
    if not QUESTIONS_BANK:
        print("Δεν υπάρχουν ερωτήσεις")
        return

    username = input("Όνομα χρήστη: ").strip()
    if not username:
        username = "Άγνωστος"

    score, total = run_quiz()
    save_result(username, score, total)

if __name__ == "__main__":
    main()