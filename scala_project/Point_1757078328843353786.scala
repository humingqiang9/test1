// Point.scala
// This file defines a case class for representing a point in 2D space.

/** A point in 2D space.
  *
  * @param x The x-coordinate of the point.
  * @param y The y-coordinate of the point.
  */
case class Point(x: Double, y: Double) {
  /** Calculates the distance from this point to another point.
    *
    * @param other The other point.
    * @return The Euclidean distance between the two points.
    */
  def distanceTo(other: Point): Double = {
    val dx = this.x - other.x
    val dy = this.y - other.y
    math.sqrt(dx * dx + dy * dy)
  }
}