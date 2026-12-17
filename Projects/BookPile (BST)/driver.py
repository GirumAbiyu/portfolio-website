from bookpile import Book_Pile

def main():

    print("*** TESTING EMPTY PILE ***")
    print("You'll need to verify that the output is correct manually.")
    b1 = Book_Pile()

    print("\n_test is_empty()")
    print(b1.is_empty())

    print("\n_test len()")
    print(len(b1))

    print("\n_test __str__()")
    print(b1)

    print("\n*** TESTING INITIALIZED PILE ***")
    books = [ "Dune", "Dragonflight", "Neuromancers", "Contact",
              "Brave New World", "Cinder", "Rust", "Random1ze",  "Sea of Rust",
              "Brave New World", "Emma", "Cinder", "Rust", "Random1ze",  "Sea of Rust",
              "All Systems Red", "Jaws"]

    my_pile = Book_Pile(books)

    print("\n_test is_empty()")
    print(my_pile.is_empty())

    print("\n_test __str__()")
    print(my_pile)

    print("\n_test len()")
    print(len(my_pile))

    print("\n_test add_book()")
    print(my_pile.add_book("The Fellowship of the Ring"))
    print(my_pile)

    print("\n_test add_book()")
    print(my_pile.add_book("The Fellowship of the Ring"))
    print(my_pile)

    print("\n_test __iter__()")
    my_pile = Book_Pile(books)
    for i in my_pile:
        print(i)

    my_pile = Book_Pile(books)
    print(f"\n_current pile:\n{my_pile}")
    print("\n_test contains()")
    print(my_pile.contains("All Systems Red"))
    print(my_pile.contains("Dragonflight"))
    print(my_pile.contains("Dune"))
    print(my_pile.contains("123456"))

    print("\n_test book_position()")
    print(my_pile.book_position("All Systems Red"))
    print(my_pile.book_position("Neuromancer"))
    print(my_pile.book_position("Dune"))
    print(my_pile.book_position("12345"))

    print("\n_test __getitem__()")
    print(my_pile[1])
    print(my_pile[5])
    print(my_pile[10])

    print(f"\n_current pile:\n{my_pile}")
    print("\n_test remove_book()")
    print(my_pile.remove_book("All Systems Red"))
    print(my_pile.remove_book("Neuromancer"))
    print(my_pile.remove_book("Dune"))
    print(my_pile.remove_book("12345"))
    print(f"\n_pile after remove_book():\n{my_pile}")
    print(f"\n_count after remove_book():\n{len(my_pile)}")

    my_pile = Book_Pile(books)
    print(f"\n_current pile:\n{my_pile}")
    print("\n_test remove_position()")
    print(my_pile.remove_position(20))
    print(my_pile.remove_position(12))
    print(my_pile.remove_position(10))
    print(my_pile.remove_position(5))
    print(my_pile.remove_position(1))
    print(f"\n_pile after remove_position():\n{my_pile}")
    print(f"\n_count after remove_position():\n{len(my_pile)}")

    my_pile = Book_Pile(books)
    print(f"\n_current pile:\n{my_pile}")
    print("\n_test rename()")
    print(my_pile.rename("Rust", "More Rust"))
    print(my_pile.rename("Bob", "More Bob"))
    print(my_pile.rename("Dragonflight", "Dragon"))
    print(my_pile.rename("All Systems Red", "Brave New World"))
    print(f"\n_pile after rename():\n{my_pile}")
    print(f"\n_count after rename():\n{len(my_pile)}")

    my_pile = Book_Pile(books)
    print("\n_test clear()")
    my_pile = Book_Pile(books)
    my_pile.clear()
    print(f"\n_pile after clear():\n{my_pile}")

    print("\n_test __eq__()")
    my_pile = Book_Pile(books)
    other_pile = Book_Pile(books)
    pile3 = Book_Pile(["A", "BB", "CCC"])
    pile4 = Book_Pile(["A", "B", "C"])
    print(my_pile == my_pile)
    print(my_pile == books)
    print(my_pile == other_pile)
    print(my_pile == pile3)
    print(pile3 == pile4)

    print("\n_big add/remove test")
    my_pile = Book_Pile()
    for i in range(100):
        my_pile.add_book(str(i))
    while not my_pile.is_empty():
        my_pile.remove_position(1)
    print(f"\n_pile after big add/remove:\n{my_pile}")
    print(f"\n_count after big add/remove:\n{len(my_pile)}")

if __name__ == "__main__":
    main()

