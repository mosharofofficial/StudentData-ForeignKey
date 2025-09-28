from django.db import models


class StudentModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    roll = models.CharField(max_length=100, null=True)
    email = models.EmailField(unique=True, null=True)
    session = models.ForeignKey("SessionModel", on_delete=models.PROTECT, null=True)
    dept = models.ForeignKey(
        "DepartmentModel", on_delete=models.PROTECT, null=True)

    def __str__(self):
        return f"{self.name} - {self.roll}"


class SessionModel(models.Model):
    sessionName = models.CharField(max_length=100, null=True)
    sessionYear = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.sessionName} - {self.sessionYear}"


class DepartmentModel(models.Model):
    deptName = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.deptName

