class Kitap:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year

    def __str__(self):
        return f"Kitap adı: {self.name}, Yazar: {self.author}, Yayın Yılı: {self.year}"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book_name):
        bulundu = False
        if not self.books:
            print("Kütüphanede kayıtlı kitap bulunmamaktadır.")
        else:
            for book in self.books:
                if book.name == book_name:
                    self.books.remove(book)
                    print(f"{book_name} kütüphaneden silindi.")
                    bulundu = True
                    break
            if not bulundu:
                print(f"{book_name} isimli kitap kütüphanede yoktur.")

    def search_by_name(self, book_name):
        bulundu = False
        if not self.books:
            print("Kütüphanede kayıtlı kitap bulunmamaktadır.")
        else:
            for book in self.books:
                if book.name == book_name:
                    print(book)
                    bulundu = True
            if not bulundu:
                print(f"{book_name} isimli bir kitap bulunmamaktadır.")

    def search_by_author(self, book_author):
        bulundu = False
        if not self.books:
            print("Kütüphanede kayıtlı kitap bulunmamaktadır.")
        else:
            for book in self.books:
                if book.author == book_author:
                    print(book)
                    bulundu = True
            if not bulundu:
                print(f"{book_author} isimli yazara ait bir kitap bulunmamaktadır.")

    def list_books(self):
        if not self.books:
            print("Kütüphande kayıtlı kitap bulunmamaktadır.")
        else:
            for i in self.books:
                print(i)

def main():
    library = Library()
    while True:
        print("\nKütüphane Arama Sistemi")
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Ara (İsime Göre)")
        print("4. Kitap Ara (Yazara Göre)")
        print("5. Tüm Kitapları Listele")
        print("6. Çıkış")

        choice = input("Seçiminizi yapın (1-6):")

        if choice == "1":
            print("Kaydetmek istediğiniz kitabın bilgilerini giriniz.")
            name = input("Kitap Adı:")
            author = input("Yazar:")
            year = input("Yayın Yılı:")
            book = Kitap(name, author, year)
            library.add_book(book)
            print(f"{name} başarıyla eklendi.")

        elif choice == "2":
            print("Silmek istediğiniz kitabın bilgilerini giriniz.")
            name = input("Kitap Adı:")
            library.remove_book(name)

        elif choice == "3":
            print("Aramak istediğiniz kitabın adını giriniz.")
            name = input("Kitap Adı:")
            print("Arama sonuçları:")
            library.search_by_name(name)

        elif choice == "4":
            print("Aramak istediğiniz yazarın adını giriniz.")
            author = input("Yazar:")
            print("Arama sonuçları:")
            library.search_by_author(author)

        elif choice == "5":
            print("Tüm kitaplar listeleniyor")
            library.list_books()

        elif choice == "6":
            print("Sistemnden çıkış yapılıyor.")
            break;

        else:
            print("Geçerli bir değer giriniz.")
main()