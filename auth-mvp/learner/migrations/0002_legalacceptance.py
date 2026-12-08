from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [("learner", "0001_initial")]
    operations = [
        migrations.CreateModel(name="LegalAcceptance", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("document", models.CharField(max_length=32)),
            ("version", models.CharField(max_length=32)),
            ("accepted_at", models.DateTimeField(auto_now_add=True)),
            ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.AddConstraint(model_name="legalacceptance", constraint=models.UniqueConstraint(fields=("user", "document", "version"), name="one_legal_acceptance_per_version")),
    ]
