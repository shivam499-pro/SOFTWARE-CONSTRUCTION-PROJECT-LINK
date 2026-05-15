from celery import Celery
from app import create_app

app = create_app()
celery = Celery('dcms', broker=app.config.get('CELERY_BROKER_URL', 'redis://localhost:6379/0'))

# Import tasks to register them
from app.tasks import batch_tasks

if __name__ == '__main__':
    celery.start()