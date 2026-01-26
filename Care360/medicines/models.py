from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    time = models.TimeField()
    quantity = models.IntegerField()
    low_stock_alert = models.IntegerField(default=5)

    def __str__(self):
        return self.name


class RoutineCheck(models.Model):
    check_name = models.CharField(max_length=100)
    date = models.DateField()
    reminder_time = models.TimeField()

    def __str__(self):
        return self.check_name

