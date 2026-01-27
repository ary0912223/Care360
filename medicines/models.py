from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    time = models.TimeField()
    quantity = models.IntegerField()
    low_stock_alert = models.IntegerField(default=5)

    def __str__(self):
        return self.name
    from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    time = models.TimeField()

    # 🔽 ADD THESE (do not remove old ones)
    total_stock = models.IntegerField()
    daily_usage = models.IntegerField()
    remaining_stock = models.IntegerField()

    low_stock_alert = models.IntegerField(default=5)

    def __str__(self):
        return self.name
    

    from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    reminder_time = models.TimeField()
    total_tablets = models.IntegerField()
    tablets_per_dose = models.IntegerField(default=1)
    low_stock_limit = models.IntegerField(default=10)

    def __str__(self):
        return self.name

    def is_low_stock(self):
        return self.total_tablets <= self.low_stock_limit




class RoutineCheck(models.Model):
    check_name = models.CharField(max_length=100)
    date = models.DateField()
    reminder_time = models.TimeField()

    def __str__(self):
        return self.check_name

