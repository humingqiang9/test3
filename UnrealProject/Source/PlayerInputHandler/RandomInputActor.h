// RandomInputActor.h
// Header file for the RandomInputActor class

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "RandomInputActor.generated.h"

UCLASS()
class UNREALPROJECT_API ARandomInputActor : public AActor
{
	GENERATED_BODY()

public:
	// Sets default values for this actor's properties
	ARandomInputActor();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

public:
	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called to bind functionality to input
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

	// Input action handlers
	UFUNCTION()
	void OnJumpPressed();

	UFUNCTION()
	void OnJumpReleased();

	UFUNCTION()
	void OnMoveForward(float Value);

	UFUNCTION()
	void OnMoveRight(float Value);

private:
	// Movement variables
	float MoveForwardValue;
	float MoveRightValue;
	bool bIsJumping;
};