# from django.db import models
# from django.contrib.auth.models import User


# class Task(models.Model):

#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE
#     )

#     task = models.CharField(max_length=200)

#     description = models.TextField(
#         blank=True,
#         null=True
#     )

#     is_completed = models.BooleanField(default=False)

#     def __str__(self):

#         return self.task