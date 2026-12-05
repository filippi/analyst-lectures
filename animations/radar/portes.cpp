// Adaptateur pour radarBUFR. Métadonnées ASCII suivies des portes float32 natives.
#include "radar_bufr/reader.hpp"
#include <iostream>
#include <iomanip>
#include <map>
#include <string>

int main(int argc, char** argv) {
    using radar_bufr::RadarMoment;
    const std::map<std::string, RadarMoment> moments = {
        {"z", RadarMoment::Reflectivity}, {"v", RadarMoment::RadialVelocity},
        {"rho", RadarMoment::CorrelationCoefficient}
    };
    if (argc != 4 || !moments.count(argv[3])) return 2;
    try {
        radar_bufr::Reader reader(argv[1]);
        for (const auto& s : reader.decode_sweeps(argv[2])) {
            if (s.moment != moments.at(argv[3])) continue;
            std::cout << std::setprecision(14) << s.observation_epoch_seconds << ' '
                << s.radar_latitude_degrees << ' ' << s.radar_longitude_degrees << ' '
                << s.radar_altitude_metres << ' ' << s.elevation_degrees << ' '
                << s.azimuth_step_degrees << ' ' << s.range_start_metres << ' '
                << s.range_step_metres << ' ' << s.azimuth_bins << ' ' << s.range_bins << '\n';
            std::cout.write(reinterpret_cast<const char*>(s.values.data()), s.values.size()*sizeof(float));
            return 0;
        }
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; }
    return 1;
}
