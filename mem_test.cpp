#include <iostream>
#include <vector>
#include <cstring>
#include "xrt/xrt_device.h"
#include "xrt/xrt_bo.h"

int main() {
    try {
        std::cout << "[1] Opening Device..." << std::endl;
        auto device = xrt::device(0); 
        
        std::cout << "[2] Allocating 1KB Buffer (Host Only)..." << std::endl;
        // FIX: Use 'host_only' instead of 'normal' for raw device access
        size_t size_in_bytes = 1024;
        auto bo = xrt::bo(device, size_in_bytes, xrt::bo::flags::host_only, 0);
        
        std::cout << "[3] Writing to Buffer..." << std::endl;
        auto bo_map = bo.map<int*>();
        bo_map[0] = 42;
        bo_map[1] = 100;
        
        std::cout << "[4] Syncing Buffer..." << std::endl;
        bo.sync(XCL_BO_SYNC_BO_TO_DEVICE);
        
        std::cout << "SUCCESS: Memory allocation and write confirmed!" << std::endl;
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "FAILURE: " << e.what() << std::endl;
        return 1;
    }
}
