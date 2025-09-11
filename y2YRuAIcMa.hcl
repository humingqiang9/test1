variable "example_var" {
  type        = string
  description = "An example variable for demonstration"
  default     = "default_value"
}

variable "instance_count" {
  type        = number
  description = "Number of instances to create"
  default     = 2
}

variable "enable_feature" {
  type        = bool
  description = "Flag to enable or disable a feature"
  default     = false
}