from django.db import models

from django.db import models

class Siswa(models.Model):
    nama = models.CharField(max_length=255)
    kelas = models.CharField(max_length=50)
    nis = models.CharField(max_length=50, unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'siswa'

    def __str__(self):
        return self.nama