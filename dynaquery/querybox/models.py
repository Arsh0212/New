from django.db import models
from utils.window_functions import list_window_functions

class SalesRecord(models.Model):
    product_name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)

    price = models.FloatField()
    quantity = models.IntegerField()
    discount = models.FloatField(default=0.0)

    total_amount = models.FloatField()
    
    order_date = models.DateField()
    customer_city = models.CharField(max_length=150)

    is_returned = models.BooleanField(default=False)
    payment_method = models.CharField(max_length=50)

    rating = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.product_name} - {self.order_date}"
    
class PartitionBy(models.Model):

    EXPRESSION_CHOICES = [(item,item) for item in list_window_functions()]
    filter = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=100, blank=True)
    orderby = models.CharField(max_length=50, blank=True)
    expression = models.CharField(max_length=100, blank=True, choices=EXPRESSION_CHOICES)
    field = models.CharField(max_length=100, blank=True)

class QueryStorage(models.Model):

    CATEGORY_CHOICES = [
        ('PARTITIONBY', 'PartitionBy'),
        ('FILTER', 'Filter'),
        ('ORDERBY', 'OrderBy'),
    ]


    order_id = models.IntegerField()
    query_category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    # query = models.ForeignKey(PartitionBy, on_delete=models.CASCADE)

    class Meta:
        ordering = ('order_id',)




