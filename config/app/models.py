from django.db import models

# Create your models here.
class ScamCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    
class ScamReport(models.Model):
    platform = models.CharField(max_length=100)
    description = models.TextField()
    amount_lost = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    category = models.ForeignKey(ScamCategory, on_delete=models.CASCADE)

    def __str__(self):
        return self.platform
    


class Story(models.Model):
    scam_type = models.CharField(max_length=100)
    story = models.TextField()
    amount_lost = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.scam_type


from django.db import models

class ScanHistory(models.Model):
    target = models.CharField(max_length=255)
    scan_type = models.CharField(max_length=50)
    risk = models.CharField(max_length=50)
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.target
