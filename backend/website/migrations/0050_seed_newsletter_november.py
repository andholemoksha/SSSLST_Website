"Seed the November 2026 monthly Newsletter edition."

from django.db import migrations


EDITION = (11, 2026, 'https://heyzine.com/flip-book/de327e59d9.html')


def seed_newsletter(apps, schema_editor):
    Newsletter = apps.get_model('website', 'Newsletter')
    month, year, flipbook_url = EDITION
    Newsletter.objects.update_or_create(
        year=year,
        month=month,
        defaults={
            'flipbook_url': flipbook_url,
            'is_active': True,
        },
    )


def unseed_newsletter(apps, schema_editor):
    Newsletter = apps.get_model('website', 'Newsletter')
    Newsletter.objects.filter(flipbook_url=EDITION[2]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0049_seed_newsletter_october'),
    ]

    operations = [
        migrations.RunPython(seed_newsletter, unseed_newsletter),
    ]
