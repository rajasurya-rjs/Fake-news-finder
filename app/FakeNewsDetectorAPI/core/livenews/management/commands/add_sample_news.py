from django.core.management.base import BaseCommand
from core.livenews.models import LiveNews
from datetime import datetime

class Command(BaseCommand):
    help = 'Adds sample news data to the database'

    def handle(self, *args, **kwargs):
        sample_news = [
            {
                'title': 'Scientists Discover New Species in Amazon Rainforest',
                'publication_date': '2025-10-28T10:00:00Z',
                'news_category': 'Science',
                'prediction': True,
                'section_id': 'science',
                'section_name': 'Science',
                'type': 'article',
                'web_url': 'https://example.com/science/new-species',
                'img_url': 'https://picsum.photos/800/400'
            },
            {
                'title': 'Global Climate Summit Addresses Environmental Challenges',
                'publication_date': '2025-10-28T09:30:00Z',
                'news_category': 'Environment',
                'prediction': True,
                'section_id': 'environment',
                'section_name': 'Environment',
                'type': 'article',
                'web_url': 'https://example.com/environment/climate-summit',
                'img_url': 'https://picsum.photos/800/400'
            },
            {
                'title': 'Tech Companies Announce New AI Breakthroughs',
                'publication_date': '2025-10-28T09:00:00Z',
                'news_category': 'Technology',
                'prediction': True,
                'section_id': 'technology',
                'section_name': 'Technology',
                'type': 'article',
                'web_url': 'https://example.com/technology/ai-breakthrough',
                'img_url': 'https://picsum.photos/800/400'
            },
            {
                'title': 'Major Sports Tournament Finals Set for Weekend',
                'publication_date': '2025-10-28T08:30:00Z',
                'news_category': 'Sport',
                'prediction': True,
                'section_id': 'sport',
                'section_name': 'Sport',
                'type': 'article',
                'web_url': 'https://example.com/sport/tournament-finals',
                'img_url': 'https://picsum.photos/800/400'
            },
            {
                'title': 'Global Economic Forum Discusses Future Trends',
                'publication_date': '2025-10-28T08:00:00Z',
                'news_category': 'Business',
                'prediction': True,
                'section_id': 'business',
                'section_name': 'Business',
                'type': 'article',
                'web_url': 'https://example.com/business/economic-forum',
                'img_url': 'https://picsum.photos/800/400'
            }
        ]

        for news in sample_news:
            LiveNews.objects.get_or_create(
                title=news['title'],
                defaults={
                    'publication_date': news['publication_date'],
                    'news_category': news['news_category'],
                    'prediction': news['prediction'],
                    'section_id': news['section_id'],
                    'section_name': news['section_name'],
                    'type': news['type'],
                    'web_url': news['web_url'],
                    'img_url': news['img_url']
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Successfully added sample news data'))