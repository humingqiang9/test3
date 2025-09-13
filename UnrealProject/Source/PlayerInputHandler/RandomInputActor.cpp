// RandomInputActor.cpp
// A simple Unreal Engine class that demonstrates player input handling

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GameFramework/InputComponent.h"
#include "GameFramework/PlayerController.h"
#include "RandomInputActor.generated.h"

UCLASS()
class ARandomInputActor : public AActor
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

// Constructor
ARandomInputActor::ARandomInputActor()
{
	// Set this actor to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;

	// Initialize variables
	MoveForwardValue = 0.0f;
	MoveRightValue = 0.0f;
	bIsJumping = false;
}

// Called when the game starts or when spawned
void ARandomInputActor::BeginPlay()
{
	Super::BeginPlay();
}

// Called every frame
void ARandomInputActor::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Handle movement based on input values
	if (MoveForwardValue != 0.0f || MoveRightValue != 0.0f)
	{
		// Get the player controller
		APlayerController* PlayerController = GetWorld()->GetFirstPlayerController();
		if (PlayerController)
		{
			// Get the forward and right directions
			FRotator Rotation = PlayerController->GetControlRotation();
			FRotator YawRotation(0, Rotation.Yaw, 0);

			FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
			FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);

			// Add movement input
			AddMovementInput(ForwardDirection, MoveForwardValue);
			AddMovementInput(RightDirection, MoveRightValue);
		}
	}
}

// Called to bind functionality to input
void ARandomInputActor::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Bind input actions
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &ARandomInputActor::OnJumpPressed);
	PlayerInputComponent->BindAction("Jump", IE_Released, this, &ARandomInputActor::OnJumpReleased);
	PlayerInputComponent->BindAxis("MoveForward", this, &ARandomInputActor::OnMoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &ARandomInputActor::OnMoveRight);
}

// Input action handlers
void ARandomInputActor::OnJumpPressed()
{
	bIsJumping = true;
	UE_LOG(LogTemp, Warning, TEXT("Jump Pressed"));
}

void ARandomInputActor::OnJumpReleased()
{
	bIsJumping = false;
	UE_LOG(LogTemp, Warning, TEXT("Jump Released"));
}

void ARandomInputActor::OnMoveForward(float Value)
{
	MoveForwardValue = Value;
	UE_LOG(LogTemp, Warning, TEXT("Move Forward: %f"), Value);
}

void ARandomInputActor::OnMoveRight(float Value)
{
	MoveRightValue = Value;
	UE_LOG(LogTemp, Warning, TEXT("Move Right: %f"), Value);
}