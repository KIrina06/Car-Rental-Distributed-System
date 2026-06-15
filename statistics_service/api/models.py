from django.db import models


class ActionEvent(models.Model):
    event_type = models.CharField(max_length=80)
    username = models.CharField(max_length=120)
    role = models.CharField(max_length=20, default='USER')
    rental_uid = models.CharField(max_length=120, blank=True)
    car_uid = models.CharField(max_length=120, blank=True)
    payment_uid = models.CharField(max_length=120, blank=True)
    price = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'action_events'