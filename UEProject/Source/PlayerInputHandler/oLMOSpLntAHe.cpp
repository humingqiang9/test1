// oLMOSpLntAHe.cpp
// Player Input Handler for Unreal Engine
// This class handles player input bindings and actions

#include "oLMOSpLntAHe.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "Engine/World.h"

// Sets default values
AoLMOSpLntAHe::AoLMOSpLntAHe()
{
 	// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
	PrimaryActorTick.bCanEverTick = true;

}

// Called when the game starts or when spawned
void AoLMOSpLntAHe::BeginPlay()
{
	Super::BeginPlay();
	
}

// Called every frame
void AoLMOSpLntAHe::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

}

// Bind input actions to functions
void AoLMOSpLntAHe::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Bind action mappings
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &AoLMOSpLntAHe::Jump);
	PlayerInputComponent->BindAction("Jump", IE_Released, this, &AoLMOSpLntAHe::StopJumping);
	
	// Bind axis mappings
	PlayerInputComponent->BindAxis("MoveForward", this, &AoLMOSpLntAHe::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &AoLMOSpLntAHe::MoveRight);
	PlayerInputComponent->BindAxis("Turn", this, &AoLMOSpLntAHe::AddControllerYawInput);
	PlayerInputComponent->BindAxis("LookUp", this, &AoLMOSpLntAHe::AddControllerPitchInput);
}

// Input action functions
void AoLMOSpLntAHe::Jump()
{
	// Implement jump logic
	ACharacter* Character = Cast<ACharacter>(GetPawn());
	if (Character)
	{
		Character->Jump();
	}
}

void AoLMOSpLntAHe::StopJumping()
{
	// Implement stop jumping logic
	ACharacter* Character = Cast<ACharacter>(GetPawn());
	if (Character)
	{
		Character->StopJumping();
	}
}

// Input axis functions
void AoLMOSpLntAHe::MoveForward(float Value)
{
	if ((Controller != nullptr) && (Value != 0.0f))
	{
		// find out which way is forward
		const FRotator Rotation = Controller->GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);

		// get forward vector
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		AddMovementInput(Direction, Value);
	}
}

void AoLMOSpLntAHe::MoveRight(float Value)
{
	if ((Controller != nullptr) && (Value != 0.0f))
	{
		// find out which way is right
		const FRotator Rotation = Controller->GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);
	
		// get right vector 
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		// add movement in that direction
		AddMovementInput(Direction, Value);
	}
}