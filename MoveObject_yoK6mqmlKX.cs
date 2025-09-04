using UnityEngine;

public class MoveObject_yoK6mqmlKX : MonoBehaviour
{
    public float speed = 5.0f;

    void Update()
    {
        // Move the object forward along its local z-axis
        transform.Translate(Vector3.forward * speed * Time.deltaTime);
    }
}