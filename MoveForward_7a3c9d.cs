using UnityEngine;

/// <summary>
/// A simple script that moves a GameObject forward continuously.
/// Attach this script to any GameObject to make it move forward.
/// </summary>
public class MoveForward : MonoBehaviour
{
    [Tooltip("Speed at which the object moves forward")]
    public float speed = 5.0f;

    void Update()
    {
        // Move the object forward along its local z-axis
        transform.Translate(Vector3.forward * speed * Time.deltaTime);
    }
}