from app.database import Base, engine
from app.models.employee import Employee  # or other models you've defined
from app.models import detection
from app.models import camera

print("📦 Creating tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created successfully")
