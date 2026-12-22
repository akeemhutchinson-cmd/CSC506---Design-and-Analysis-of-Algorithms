from stack import Stack
from queue_ds import Queue
from dequeue_ds import Deque
from linked_list import LinkedList


def is_balanced(text):
    """Stack example: return True when every bracket has a matching partner."""
    pairs = {")": "(", "]": "[", "}": "{"}
    pile = Stack()

    for ch in text:
        if ch in "([{":
            pile.push(ch)
        elif ch in pairs:
            if pile.isEmpty():
                return False
            if pile.pop() != pairs[ch]:
                return False

    return pile.isEmpty()


def serve_customers(names):
    """Queue example: serve customers in the order they arrived."""
    shop_line = Queue()

    for name in names:
        shop_line.enqueue(name)

    while not shop_line.isEmpty():
        print("Now serving:", shop_line.dequeue())


def is_palindrome(word):
    """Deque example: compare the front letter with the rear letter."""
    letters = Deque()

    for ch in word:
        letters.addRear(ch)

    while letters.size() > 1:
        if letters.removeFront() != letters.removeRear():
            return False

    return True


def manage_binder():
    """LinkedList example: add, find, and trade away cards."""
    binder = LinkedList()
    binder.insert("Charizard")
    binder.insert("Eevee")
    binder.insert("Wartortle")
    binder.display()
    print("Has Eevee:", binder.search("Eevee"))
    binder.delete("Eevee")
    binder.display()


if __name__ == "__main__":
    print("--- Stack: bracket checker ---")
    print(is_balanced("(Pikachu [Eevee] {Mew})"))
    print(is_balanced("(Pikachu [Eevee)]"))

    print("--- Queue: card shop line ---")
    serve_customers(["Ash", "Misty", "Brock"])

    print("--- Deque: palindrome check ---")
    print(is_palindrome("eevee"))
    print(is_palindrome("mewtwo"))

    print("--- LinkedList: card binder ---")
    manage_binder()
