from django.db import models



class PostgresCommands(models.Model):
    # We use db_table so Django looks for your manually created table
    command = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    

    class Meta:
        managed = False  # Tells Django: "I created this table manually, don't delete it!"
        db_table = 'postgres_commands'

    def __str__(self):
        return self.command 
