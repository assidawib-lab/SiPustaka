from django.db import models

from django.db import models

class Buku(models.Model):
    judul = models.CharField(max_length=255)
    pengarang = models.CharField(max_length=255)
    ketagori = models.CharField(max_length=100)
    penerbit = models.CharField(max_length=255)
    tahun_terbit = models.IntegerField()
    rak = models.CharField(max_length=50)
    stok = models.IntegerField()
    deskripsi = models.TextField(blank=True)

    class Meta:
        db_table = 'buku'

    def __str__(self):
        return self.judul