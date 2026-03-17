from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Category nomi")
    slug = models.SlugField(max_length=255, unique=True)
    icon = models.CharField(max_length=255, unique=True, verbose_name="Category Icon")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategoriya "
        verbose_name_plural = "Kategoriyalar"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name="Nomi")
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    qauntity = models.IntegerField(default=0, verbose_name="Soni")
    available = models.BooleanField(default=False, verbose_name="Mavjud")
    
    discount = models.IntegerField(default=0, verbose_name="Chegirma (%)")
    is_sale = models.BooleanField(default=False, verbose_name="Chegirmada")
    
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, verbose_name="Kategoriyasi"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mahsulot "
        verbose_name_plural = "Mahsulotlar"
        ordering = ["name"]

    def get_image(self):
        product_images = self.images.all()
        if product_images:
            return product_images[0].image.url
        else:
            return "-"
        
    def sale_price(self):
        if self.is_sale:
            return self.price - (self.price * self.discount / 100)
        return self.price

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    image = models.ImageField(upload_to="electro_images/", verbose_name="Rasm")
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, verbose_name="Mahsulot", related_name='images'
    )

    class Meta:
        verbose_name = "Mahsulot Rasmi "
        verbose_name_plural = "Mahsulot rasmlari"
        ordering = ["product"]

    def __str__(self):
        return self.product.name
