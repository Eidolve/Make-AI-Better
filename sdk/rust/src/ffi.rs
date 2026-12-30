//! The C header specifies input lifetimes and ownership for each returned string.
use super::{compose, join, Language};
use std::ffi::{c_char, CStr, CString};
use std::ptr::null_mut;

unsafe fn input<'a>(s: *const c_char) -> Option<&'a str> {
    if s.is_null() {return None}
    CStr::from_ptr(s).to_str().ok()
}

fn language(code: &str) -> Option<Language> {
    match code {
        "en" => Some(Language::En),
        "zh-CN" => Some(Language::ZhCn),
        _ => None,
    }
}

fn ids(s: &str) -> Vec<&str> {
    if s.is_empty() {vec![]} else {s.split(',').map(str::trim).collect()}
}

fn output(body: Option<String>) -> *mut c_char {
    body.and_then(|s| CString::new(s).ok()).map_or(null_mut(), CString::into_raw)
}

#[no_mangle]
pub unsafe extern "C" fn mab_join(keys: *const c_char, lang: *const c_char) -> *mut c_char {
    output((|| {
        join(&ids(input(keys)?), language(input(lang)?)?).ok()
    })())
}

#[no_mangle]
pub unsafe extern "C" fn mab_compose(task: *const c_char, aim: *const c_char,
    object: *const c_char, mode: *const c_char, selected: *const c_char, lang: *const c_char)
    -> *mut c_char {
    output((|| {
        compose(input(task)?, input(aim)?, input(object)?, input(mode)?,
                &ids(input(selected)?), language(input(lang)?)?).ok()
    })())
}

#[no_mangle]
pub unsafe extern "C" fn mab_free(s: *mut c_char) {
    if !s.is_null() {drop(CString::from_raw(s))}
}
