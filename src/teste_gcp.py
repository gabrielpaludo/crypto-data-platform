from google.cloud import storage

client = storage.Client()

buckets = list(client.list_buckets())

print('Conectado ao GCP!')
print(buckets)
