from django.db import models

class SkillRecord(models.Model):
    username = models.CharField(max_length=100, unique=True)
    skill_index = models.IntegerField()
    stars = models.IntegerField()
    forks = models.IntegerField()
    repo_count = models.IntegerField()

    def __str__(self):
        return self.username