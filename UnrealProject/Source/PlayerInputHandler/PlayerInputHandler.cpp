// PlayerInputHandler.cpp
#include "PlayerInputHandler.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/Controller.h"
#include "Components/InputComponent.h"

// Constructor
APlayerInputHandler::APlayerInputHandler()
{
	// Set this controller to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;
	
	// Initialize movement variables
	MoveForwardValue = 0.0f;
	MoveRightValue = 0.0f;
}

// Called when the game starts or when spawned
void APlayerInputHandler::BeginPlay()
{
	Super::BeginPlay();
}

// Called every frame
void APlayerInputHandler::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

// Setup input component
void APlayerInputHandler::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Ensure we have a valid input component
	if (InputComponent)
	{
		// Bind movement events
		InputComponent->BindAxis("MoveForward", this, &APlayerInputHandler::MoveForward);
		InputComponent->BindAxis("MoveRight", this, &APlayerInputHandler::MoveRight);
		InputComponent->BindAxis("Turn", this, &APlayerInputHandler::Turn);
		InputComponent->BindAxis("LookUp", this, &APlayerInputHandler::LookUp);

		// Bind action events
		InputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputHandler::Jump);
		InputComponent->BindAction("Jump", IE_Released, this, &APlayerInputHandler::StopJumping);
	}
}

// Move forward/backward
void APlayerInputHandler::MoveForward(float Value)
{
	if (Value != 0.0f)
	{
		// Store value for use in Tick if needed
		MoveForwardValue = Value;
		
		// Get the controlled pawn (character)
		if (APawn* ControlledPawn = GetPawn())
		{
			// Get forward direction
			const FRotator Rotation = ControlledPawn->GetControlRotation();
			const FRotator YawRotation(0, Rotation.Yaw, 0);

			// Get forward vector
			const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
			
			// Add movement in that direction
			ControlledPawn->AddMovementInput(Direction, Value);
		}
	}
	else
	{
		MoveForwardValue = 0.0f;
	}
}

// Move right/left
void APlayerInputHandler::MoveRight(float Value)
{
	if (Value != 0.0f)
	{
		// Store value for use in Tick if needed
		MoveRightValue = Value;
		
		// Get the controlled pawn (character)
		if (APawn* ControlledPawn = GetPawn())
		{
			// Get right direction
			const FRotator Rotation = ControlledPawn->GetControlRotation();
			const FRotator YawRotation(0, Rotation.Yaw, 0);

			// Get right vector
			const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
			
			// Add movement in that direction
			ControlledPawn->AddMovementInput(Direction, Value);
		}
	}
	else
	{
		MoveRightValue = 0.0f;
	}
}

// Turn (mouse X-axis)
void APlayerInputHandler::Turn(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddYawInput(Rate * BaseTurnRate * GetWorld()->GetDeltaSeconds());
}

// Look up/down (mouse Y-axis)
void APlayerInputHandler::LookUp(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddPitchInput(Rate * BaseLookUpRate * GetWorld()->GetDeltaSeconds());
}

// Jump action
void APlayerInputHandler::Jump()
{
	if (APawn* ControlledPawn = GetPawn())
	{
		ControlledPawn->Jump();
	}
}

// Stop jumping
void APlayerInputHandler::StopJumping()
{
	if (APawn* ControlledPawn = GetPawn())
	{
		ControlledPawn->StopJumping();
	}
}