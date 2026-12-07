"Set the cover image for the November 2026 Newsletter edition."

from django.db import migrations


COVER_IMAGE = '/assets/newsletter/newsletter-11-november.png'


def seed_cover_image(apps, schema_editor):
    Newsletter = apps.get_model('website', 'Newsletter')
    Newsletter.objects.filter(year=2026, month=11).update(
        cover_image_url=COVER_IMAGE,
    )


def unseed_cover_image(apps, schema_editor):
    Newsletter = apps.get_model('website', 'Newsletter')
    Newsletter.objects.filter(year=2026, month=11).update(
        cover_image_url='',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0050_seed_newsletter_november'),
    ]

    operations = [
        migrations.RunPython(seed_cover_image, unseed_cover_image),
    ]
