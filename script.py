import boto3
import os
import mimetypes

BUCKET_NAME = 'testbucketarsen'
REPORT_DIR = 'allure-report'
S3_FOLDER_NAME = 'latest-run'


def upload_folder_to_s3():
    if not os.path.exists(REPORT_DIR):
        print(f"❌ Помилка: Папку {REPORT_DIR} не знайдено.")
        return

    s3_client = boto3.client('s3')
    print(f"⏳ Починаю завантаження папки {REPORT_DIR} в бакет {BUCKET_NAME}/{S3_FOLDER_NAME}...")

    for root, dirs, files in os.walk(REPORT_DIR):
        for file in files:
            local_path = os.path.join(root, file)

            relative_path = os.path.relpath(local_path, REPORT_DIR)

            s3_path = f"{S3_FOLDER_NAME}/{relative_path}".replace("\\", "/")  # Заміна для Windows

            content_type, _ = mimetypes.guess_type(local_path)
            if content_type is None:
                content_type = 'binary/octet-stream'  # Дефолтний тип

            try:
                s3_client.upload_file(
                    Filename=local_path,
                    Bucket=BUCKET_NAME,
                    Key=s3_path,
                    ExtraArgs={'ContentType': content_type}
                )
                print(f"  -> Завантажено: {s3_path} ({content_type})")
            except Exception as e:
                print(f"❌ Помилка завантаження {local_path}: {e}")

    print("✅ Завантаження Allure-звіту завершено!")

    report_url = f"https://{BUCKET_NAME}.s3.us-east-2.amazonaws.com/{S3_FOLDER_NAME}/index.html"
    print(f"🔗 Відкрити Allure Report: {report_url}")


if __name__ == "__main__":
    upload_folder_to_s3()