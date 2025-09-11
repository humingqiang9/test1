import grpc
import profile_pb2
import profile_pb2_grpc

def run():
    # Подключаемся к серверу
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = profile_pb2_grpc.ProfileServiceStub(channel)
        
        # Запрашиваем профиль с ID 1
        request = profile_pb2.GetProfileRequest(id=1)
        response = stub.GetProfile(request)
        
        if response.found:
            print("Profile found:")
            print(f"  ID: {response.profile.id}")
            print(f"  Name: {response.profile.name}")
            print(f"  Email: {response.profile.email}")
            print(f"  Age: {response.profile.age}")
        else:
            print("Profile not found")

        # Запрашиваем профиль с ID 3 (которого нет)
        request = profile_pb2.GetProfileRequest(id=3)
        response = stub.GetProfile(request)
        
        if response.found:
            print("\nProfile found:")
            print(f"  ID: {response.profile.id}")
            print(f"  Name: {response.profile.name}")
            print(f"  Email: {response.profile.email}")
            print(f"  Age: {response.profile.age}")
        else:
            print("\nProfile with ID 3 not found")

if __name__ == '__main__':
    run()