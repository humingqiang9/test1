// oLMOSpLntAHe.h
// Player Input Handler for Unreal Engine
// This class handles player input bindings and actions

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "oLMOSpLntAHe.generated.h"

UCLASS()
class UEPROJECT_API AoLMOSpLntAHe : public ACharacter
{
	GENERATED_BODY()

public:
	// Sets default values for this character
	AoLMOSpLntAHe();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

public:	
	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called to bind functionality to input
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;
	
	// Input actions
	UFUNCTION()
	void Jump();

	UFUNCTION()
	void StopJumping();
	
	// Input axes
	UFUNCTION()
	void MoveForward(float Value);

	UFUNCTION()
	void MoveRight(float Value);

	UFUNCTION()
	void Turn(float Rate);

	UFUNCTION()
	void LookUp(float Rate);
};