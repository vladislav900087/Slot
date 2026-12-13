from fastapi import FastAPI


app = FastAPI(
    title='Slot',
    version='1.0'
)


@app.get('/health')
def get_health():
    return {'status': 'ok'}