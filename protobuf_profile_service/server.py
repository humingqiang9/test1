import grpc
from concurrent import futures
import time
import profile_pb2
import profile_pb2_grpc

# Реализация сервиса
class ProfileServiceServicer(profile_pb2_grpc.ProfileServiceServicer):
    def __init__(self):
        # Имитация базы данных профилей
        self.profiles = {
            1: profile_pb2.Profile(id=1, name="Alice Smith", email="alice@example.com", age=30),
            2: profile_pb2.Profile(id=2, name="Bob Johnson", email="bob@example.com", age=25),
        }

    def GetProfile(self, request, context):
        profile = self.profiles.get(request.id)
        if profile:
            return profile_pb2.GetProfileResponse(profile=profile, found=True)
        else:
            return profile_pb2.GetProfileResponse(found=False)

# Функция для запуска сервера
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    profile_pb2_grpc.add_ProfileServiceServicer_to_server(ProfileServiceServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Server started on port 50051")
    try:
        while True:
            time.sleep(86400)  # Спим вечно
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == '__main__':
    serve()