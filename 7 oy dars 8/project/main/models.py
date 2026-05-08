from django.db import models
from django.core.validators import FileExtensionValidator
from django.contrib.auth.models import User
 

class Field(models.Model):
    name = models.CharField(max_length=250, verbose_name="Soha nomi")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")

    def __str__(self):
        return self.name
     
    def __repr__(self):
        return f"PK: {self.pk} , name : {self.name}"
    
    class Meta:
        verbose_name = 'Soha'
        verbose_name_plural = 'Sohalar'
        ordering = ('name',)



class Author(models.Model):

    STATUS = [  
        ('alive' , 'ALIVE'),
        ('dead' , 'DEAD')
    ]


    full_name = models.CharField(max_length=150 , verbose_name="F.I.O")
    adress = models.CharField(null=True , blank=True , verbose_name='manzili')
    living_status = models.CharField(choices=STATUS , default='alive' , verbose_name='tiriklik_statusi')
    age = models.PositiveSmallIntegerField(null=True , blank=True , verbose_name= 'Yoshi' , help_text="O'lik bo'lsa hech narsa yozmang")
    died_year = models.PositiveSmallIntegerField(null=True , blank=True , verbose_name='olgan yili' , help_text="Tirik bo'lsa hech narsa yozmang")


    def __str__(self):
        return self.full_name
    
    def __repr__(self):
        return f"PK: {self.pk} , name : {self.full_name}"
    
    class Meta:
        verbose_name = 'Muallif'
        verbose_name_plural = 'Mualliflar'
        ordering = ('-full_name',)



class Company(models.Model):
    name = models.CharField(max_length=255, verbose_name="Kompaniya nomi")
    adress = models.CharField(max_length=500 , null=True , blank=True, verbose_name="Manzil")

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk : {self.pk} name : {self.name}"
    
    class Meta:
        verbose_name = 'Kompaniya'
        verbose_name_plural = 'Kompaniyalar'
        ordering = ('name',)


class Job(models.Model):
    name = models.CharField(max_length=250, verbose_name="Ish nomi")
    salary = models.DecimalField(max_digits=10 , decimal_places=2, verbose_name="Maosh")
    address = models.CharField(max_length=250, verbose_name="Manzil")
    description = models.TextField(null=True , blank=True, verbose_name="Tavsif")
    image = models.ImageField(upload_to='images/' , null=True , blank=True, verbose_name="Rasm")
    videos = models.FileField(upload_to='videos/' , null=True , blank=True , validators=[FileExtensionValidator(['mp4' , 'avi' , 'mov'])], verbose_name="Video")
    field = models.ForeignKey(Field , on_delete=models.CASCADE , related_name='job', verbose_name="Soha")
    author = models.ManyToManyField(Author , related_name='authors', verbose_name="Muallif")
    company = models.ForeignKey(Company , on_delete=models.SET_NULL , null=True, verbose_name="Kompaniya")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"PK: {self.pk} , name : {self.name}"

    class Meta:
        verbose_name = 'Ish'
        verbose_name_plural = 'Ishlar'
        ordering = ('created',)


class Comment(models.Model):

    text = models.TextField(max_length=500, verbose_name="Izoh")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")
    job = models.ForeignKey(Job , on_delete=models.CASCADE, verbose_name="Ish")
    user = models.ForeignKey(User , on_delete=models.SET_NULL , null=True, verbose_name="Foydalanuvchi")
    edited = models.BooleanField(default=False, verbose_name="Tahrirlangan")

    def __str__(self):
        return self.user.username
    
    def __repr__(self):
        return f"Pk : {self.pk}. {self.text}"
    
    class Meta:
        verbose_name = 'Izoh'
        verbose_name_plural = 'Izohlar'
        ordering = ('-created',)

    
class LikedJobs(models.Model):
    job = models.ForeignKey(Job , on_delete=models.CASCADE, verbose_name="Ish")
    user = models.ForeignKey(User , on_delete=models.CASCADE, verbose_name="Foydalanuvchi")

    class Meta:
        verbose_name = "Saqlangan ish"
        verbose_name_plural = "Saqlangan ishlar"