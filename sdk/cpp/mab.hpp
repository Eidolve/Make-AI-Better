#pragma once
#include "../c/mab.h"
#include <memory>
#include <stdexcept>
#include <string>

namespace mab {
inline std::string take(char *raw) {
    std::unique_ptr<char, decltype(&mab_free)> text(raw, mab_free);
    if (!text) throw std::invalid_argument("Unknown entry, invalid input or incompatible selection");
    return std::string(text.get());
}
inline std::string join(const std::string &ids, const std::string &language = "en") {
    return take(mab_join(ids.c_str(), language.c_str()));
}
inline std::string compose(const std::string &task, const std::string &aim,
                           const std::string &object, const std::string &mode,
                           const std::string &ids = "", const std::string &language = "en") {
    return take(mab_compose(task.c_str(), aim.c_str(), object.c_str(),
                            mode.c_str(), ids.c_str(), language.c_str()));
}
}
