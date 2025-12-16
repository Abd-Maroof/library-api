from django.db import models
<<<<<<< HEAD
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class Author(models.Model):
    name = models.CharField(max_length=255)  # author name
    bio = models.TextField(blank=True)  # optional short bio

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=255)
    
    # many-to-many: one book can have multiple authors
    author = models.ManyToManyField(Author, related_name='books')

    isbn = models.CharField(max_length=13, unique=True)  # unique ISBN
    year_publication = models.PositiveIntegerField()
    genre = models.CharField(max_length=100)

    copies_total = models.PositiveIntegerField()  # total copies in library
    copies_available = models.PositiveIntegerField()  # copies available to borrow

    image_cover = models.ImageField(
        upload_to='book_covers/',  # folder for book cover images
        blank=True,
        null=True
    )

    def save(self, *args, **kwargs):
        # when adding a new book, available copies = total copies
        if not self.pk:
            self.copies_available = self.copies_total
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class BorrowingRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrowings')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrow_records')
    
    date_borrow = models.DateTimeField(auto_now_add=True)
    date_due = models.DateTimeField(blank=True, null=True)
    date_return = models.DateTimeField(blank=True, null=True)
    returned_is = models.BooleanField(default=False)

    BORROW_DAYS = 14  # borrow duration in days

    def borrow_book(self):
        # call this method when a user borrows a book
        self.date_due = self.date_borrow + timedelta(days=self.BORROW_DAYS)
        self.book.copies_available -= 1
        self.book.save()

    def return_book(self):
        # call this method when a user returns a book
        self.date_return = timezone.now()
        self.book.copies_available += 1
        self.book.save()
        self.returned_is = True

    def __str__(self):
        return f"{self.user.username} borrowed {self.book.title}"
=======

# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)
    published_date=models.DateField()
    genre=models.CharField(max_length=50)
    def __str__(self):
        return self.title
    
>>>>>>> main
