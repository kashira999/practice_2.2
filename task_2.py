import psutil

print("=" * 45)
print("СИСТЕМНЫЙ МОНИТОР")
print("=" * 45)

# CPU
cpu = psutil.cpu_percent(interval=1)
print(f"\nЗагрузка CPU: {cpu}%")

# RAM
ram = psutil.virtual_memory()
print(f"\nОперативная память:")
print(f"  Использовано: {ram.percent}%")
print(f"  Всего: {ram.total / (1024**3):.1f} GB")

# Диск
disk = psutil.disk_usage('/')
print(f"\nДиск:")
print(f"  Загруженность: {disk.percent}%")
print(f"  Всего: {disk.total / (1024**3):.1f} GB")
print(f"  Свободно: {disk.free / (1024**3):.1f} GB")

print("\n" + "=" * 45)