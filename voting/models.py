from django.db import models
from django.contrib.auth.models import User
class Voting_Status(models.Model):
    is_active = models.BooleanField()
    def __str__(self):
        return 'active' if self.is_active else 'inactive'
class Presidents(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='voting/presidents/')
    @property
    def like_count(self):
        return self.votes.filter(value=1).count()
    def __str__(self):
        return self.name
class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    president = models.ForeignKey(Presidents, related_name='votes', on_delete=models.CASCADE)
    value = models.IntegerField(choices=[(1,'like')])
    class Meta:
        unique_together = ('user', 'president')