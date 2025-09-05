<?php

class Car {
    private $brand;
    private $model;
    private $isRunning;
    
    public function __construct($brand, $model) {
        $this->brand = $brand;
        $this->model = $model;
        $this->isRunning = false;
    }
    
    public function start() {
        if ($this->isRunning) {
            return "汽车已经在运行中";
        } else {
            $this->isRunning = true;
            return "汽车启动成功";
        }
    }
    
    public function stop() {
        if (!$this->isRunning) {
            return "汽车已经停止";
        } else {
            $this->isRunning = false;
            return "汽车已停止";
        }
    }
    
    public function getBrand() {
        return $this->brand;
    }
    
    public function getModel() {
        return $this->model;
    }
    
    public function getStatus() {
        return $this->isRunning ? "运行中" : "已停止";
    }
}

?>